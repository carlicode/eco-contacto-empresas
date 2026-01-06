#!/usr/bin/env python3
"""
Extractor mejorado: agrupa bloques por cercanía geométrica (cada tarjeta) y asigna enlaces por intersección de bbox.
"""
import fitz
import json
import pandas as pd
import re
from typing import List, Dict, Any, Tuple

MARGIN = 15  # margen de proximidad para agrupar bloques


def rects_overlap(r1: Tuple[float, float, float, float], r2: Tuple[float, float, float, float], margin: float = MARGIN) -> bool:
    return not (r1[2] + margin < r2[0] or r2[2] + margin < r1[0] or r1[3] + margin < r2[1] or r2[3] + margin < r1[1])


def merge_rect(r1, r2):
    return (min(r1[0], r2[0]), min(r1[1], r2[1]), max(r1[2], r2[2]), max(r1[3], r2[3]))


def parse_company(text: str) -> Dict[str, Any]:
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    empresa = {
        'nombre': '',
        'descripcion': '',
        'direccion': '',
        'telefonos': []
    }

    # Nombre: primero con indicador legal o mayúsculas largas antes de dirección
    dir_idx = None
    for idx, l in enumerate(lines):
        if re.search(r'Direcci[óo]n', l, re.IGNORECASE):
            dir_idx = idx
            break

    candidate_lines = lines[:dir_idx] if dir_idx is not None else lines
    for l in candidate_lines:
        if any(ind in l.upper() for ind in ['S.R.L', 'S.A', 'LTDA', 'S.C.', ' SRL', ' SA ']):
            empresa['nombre'] = l
            break
    if not empresa['nombre'] and candidate_lines:
        for l in candidate_lines:
            if l.isupper() and 5 < len(l) < 120:
                empresa['nombre'] = l
                break
    if not empresa['nombre'] and candidate_lines:
        empresa['nombre'] = ' '.join(candidate_lines[:2])[:150]

    # Dirección
    dir_match = re.search(r'Direcci[óo]n:?\s*(.+)', text, re.IGNORECASE)
    if dir_match:
        dir_text = dir_match.group(1).strip()
        dir_text = ' '.join(dir_text.split())
        empresa['direccion'] = dir_text

    # Teléfonos
    for m in re.findall(r'Tel[éf]*:?\s*([0-9\s\-–—,/\.]+)', text, re.IGNORECASE):
        for t in re.split(r'[\s,/–—-]+', m):
            t = t.strip()
            if t.isdigit() and len(t) >= 6:
                empresa['telefonos'].append(t)

    # Descripción: texto entre nombre y dirección
    if dir_idx is not None:
        desc_lines = [l for l in candidate_lines if l != empresa['nombre']]
        desc = ' '.join(desc_lines)
        desc = ' '.join(desc.split())
        if 20 < len(desc) < 800:
            empresa['descripcion'] = desc

    return empresa


def extract(pdf_path: str) -> List[Dict[str, Any]]:
    doc = fitz.open(pdf_path)
    all_companies = []
    for page_num in range(len(doc)):
        page = doc[page_num]
        links = page.get_links() or []
        link_items = []
        for l in links:
            if 'uri' in l:
                rect = (l['from'][0], l['from'][1], l['from'][2], l['from'][3])
                link_items.append((rect, l['uri']))

        blocks = page.get_text('blocks')
        # filter text blocks only
        text_blocks = []
        for b in blocks:
            if len(b) < 5:
                continue
            txt = b[4]
            if not txt or '<image:' in txt:
                continue
            rect = (b[0], b[1], b[2], b[3])
            text_blocks.append((rect, txt))
        # sort by y,x
        text_blocks.sort(key=lambda x: (x[0][1], x[0][0]))

        groups = []  # list of (rect, [texts])
        for rect, txt in text_blocks:
            placed = False
            for gi, (grect, gtexts) in enumerate(groups):
                if rects_overlap(rect, grect):
                    groups[gi] = (merge_rect(grect, rect), gtexts + [txt])
                    placed = True
                    break
            if not placed:
                groups.append((rect, [txt]))

        companies_page = []
        for grect, gtexts in groups:
            text = '\n'.join(gtexts)
            if 'Direcci' not in text or 'Telf' not in text:
                continue
            comp = parse_company(text)
            if comp['direccion'] and comp['nombre']:
                comp['pagina'] = page_num + 1
                # assign links that overlap group rect
                comp_links = []
                for lrect, uri in link_items:
                    if rects_overlap(lrect, grect, margin=5):
                        comp_links.append(uri)
                comp['enlaces'] = list(dict.fromkeys(comp_links))  # unique
                companies_page.append(comp)
        all_companies.extend(companies_page)
        if page_num % 10 == 0:
            print(f"Página {page_num+1}: {len(companies_page)} empresas")

    doc.close()
    # dedup by nombre + direccion
    seen = set()
    unique = []
    for c in all_companies:
        key = (c['nombre'].upper().strip(), c['direccion'].upper().strip())
        if key in seen:
            continue
        seen.add(key)
        unique.append(c)
    print(f"Total unique: {len(unique)}")
    return unique


def save(empresas: List[Dict[str, Any]], base: str):
    with open(base + '_completo.json', 'w', encoding='utf-8') as f:
        json.dump(empresas, f, ensure_ascii=False, indent=2)
    df = pd.DataFrame([
        {
            'Nombre': e.get('nombre',''),
            'Sector': e.get('sector',''),
            'Descripción': e.get('descripcion',''),
            'Dirección': e.get('direccion',''),
            'Teléfonos': ', '.join(e.get('telefonos',[])),
            'Enlaces': ', '.join(e.get('enlaces',[])),
            'Página': e.get('pagina','')
        } for e in empresas
    ])
    df.to_excel(base + '_completo.xlsx', index=False)
    # primeras 30 páginas
    empresas30 = [e for e in empresas if e.get('pagina', 999) <= 30]
    with open(base + '.json', 'w', encoding='utf-8') as f:
        json.dump(empresas30, f, ensure_ascii=False, indent=2)
    df[df['Página']<=30].to_excel(base + '.xlsx', index=False)


def main():
    pdf = '/Users/carli.code/Desktop/eco-contacto-empresas/Directorio Empresarial ICAM 2025  OP.pdf'
    base = '/Users/carli.code/Desktop/eco-contacto-empresas/empresas_icam_2025'
    empresas = extract(pdf)
    print(f"Empresas extraídas: {len(empresas)}")
    save(empresas, base)

if __name__ == '__main__':
    main()
