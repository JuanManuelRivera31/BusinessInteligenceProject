# -*- coding: utf-8 -*-
"""Ayudantes para escribir visual.json en formato PBIR (Power BI Project).
Las estructuras salen de los visual.json reales del informe (incluida la página _plantillas)
y de los nombres de objetos del esquema oficial de temas.
"""
import json
import os
import shutil

VC = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.12.0/schema.json"
PG = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json"
HTMLV = "htmlContent443BE3AD55E043BF878BED274D3A6855"
FACT = "Fact_Inscripciones"


# ---------- literales ----------
def D(x):
    return {"expr": {"Literal": {"Value": f"{x}D"}}}


def I(x):
    return {"expr": {"Literal": {"Value": f"{x}L"}}}


def S(s):
    return {"expr": {"Literal": {"Value": "'" + str(s).replace("'", "''") + "'"}}}


def B(b):
    return {"expr": {"Literal": {"Value": "true" if b else "false"}}}


def C(hexcolor):
    return {"solid": {"color": S(hexcolor)}}


def M(name, ent=FACT):
    return {"expr": {"Measure": {"Expression": {"SourceRef": {"Entity": ent}}, "Property": name}}}


# ---------- campos ----------
def col(ent, prop):
    return {"Column": {"Expression": {"SourceRef": {"Entity": ent}}, "Property": prop}}


def meas(name, ent=FACT):
    return {"Measure": {"Expression": {"SourceRef": {"Entity": ent}}, "Property": name}}


def pc(ent, prop, active=None, display=None):
    p = {"field": col(ent, prop), "queryRef": f"{ent}.{prop}", "nativeQueryRef": prop}
    if active is not None:
        p["active"] = active
    if display:
        p["displayName"] = display
    return p


def pm(name, ent=FACT, display=None):
    p = {"field": meas(name, ent), "queryRef": f"{ent}.{name}", "nativeQueryRef": name}
    if display:
        p["displayName"] = display
    return p


def role(*projs, field_parameters=None):
    r = {"projections": list(projs)}
    if field_parameters:
        r["fieldParameters"] = field_parameters
    return r


# ---------- selectores ----------
def sel_val(ent, prop, value):
    return {"data": [{"scopeId": {"Comparison": {"ComparisonKind": 0, "Left": col(ent, prop),
                                                  "Right": {"Literal": {"Value": "'" + value.replace("'", "''") + "'"}}}}}]}


def sel_meta(query_ref):
    return {"metadata": query_ref}


def colores_por_valor(ent, prop, mapa, prop_name="fill"):
    return [{"properties": {prop_name: C(c)}, "selector": sel_val(ent, prop, v)} for v, c in mapa.items()]


# ---------- filtros ----------
def _cond_in(prop, values, src="s"):
    return {"In": {"Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": src}}, "Property": prop}}],
                   "Values": [[{"Literal": {"Value": "'" + v.replace("'", "''") + "'"}}] for v in values]}}


def filtro_in(ent, prop, values):
    return {"Version": 2, "From": [{"Name": "s", "Entity": ent, "Type": 0}],
            "Where": [{"Condition": _cond_in(prop, values)}]}


def filtro_not_in(ent, prop, values):
    return {"Version": 2, "From": [{"Name": "s", "Entity": ent, "Type": 0}],
            "Where": [{"Condition": {"Not": {"Expression": _cond_in(prop, values)}}}]}


def filter_config(*filters):
    return {"filters": list(filters)}


def fc_categorica(name, ent, prop, flt):
    return {"name": name, "field": col(ent, prop), "type": "Categorical", "filter": flt}


def fc_topn(name, ent, prop, n, order_measure):
    """Filtro Top N por medida (para mostrar solo las N categorías con mayor valor)."""
    return {
        "name": name, "field": col(ent, prop), "type": "TopN",
        "filter": {
            "Version": 2,
            "From": [{"Name": "subquery", "Expression": {"Subquery": {"Query": {
                "Version": 2,
                "From": [{"Name": "d", "Entity": ent, "Type": 0}, {"Name": "f", "Entity": FACT, "Type": 0}],
                "Select": [{"Column": {"Expression": {"SourceRef": {"Source": "d"}}, "Property": prop}, "Name": "field"}],
                "OrderBy": [{"Direction": 2, "Expression": {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": order_measure}}}],
                "Top": n}}}, "Type": 2},
                     {"Name": "d", "Entity": ent, "Type": 0}],
            "Where": [{"Condition": {"In": {"Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "d"}}, "Property": prop}}],
                                             "Table": {"SourceRef": {"Source": "subquery"}}}}}]}}


# ---------- contenedor ----------
def vco(title=None, subtitle_measure=None, subtitle_text=None, alt=None, show_title=None, transparent=False,
        no_border=False, tooltip_page=None, padding=None):
    o = {}
    if title is not None:
        o["title"] = [{"properties": {"show": B(True), "text": S(title)}}]
    elif show_title is False:
        o["title"] = [{"properties": {"show": B(False)}}]
    if subtitle_measure:
        o["subTitle"] = [{"properties": {"show": B(True), "text": M(subtitle_measure)}}]
    elif subtitle_text:
        o["subTitle"] = [{"properties": {"show": B(True), "text": S(subtitle_text)}}]
    if alt:
        o["general"] = [{"properties": {"altText": S(alt)}}]
    if transparent:
        o["background"] = [{"properties": {"show": B(False)}}]
    if transparent or no_border:
        o["border"] = [{"properties": {"show": B(False)}}]
        o["dropShadow"] = [{"properties": {"show": B(False)}}]
    if tooltip_page:
        o["visualTooltip"] = [{"properties": {"type": S("ReportPage"), "section": S(tooltip_page)}}]
    if padding is not None:
        o["padding"] = [{"properties": {"top": D(padding), "bottom": D(padding), "left": D(padding), "right": D(padding)}}]
    return o


def container(name, x, y, w, h, z, tab, visual, filters=None, hidden=False):
    c = {"$schema": VC, "name": name,
         "position": {"x": x, "y": y, "z": z, "height": h, "width": w, "tabOrder": tab},
         "visual": visual}
    if filters:
        c["filterConfig"] = filters
    if hidden:
        c["isHidden"] = True
    return c


# ---------- tipos de visual ----------
def html(measure, alt):
    return {"visualType": HTMLV,
            "query": {"queryState": {"content": role(pm(measure))}},
            "objects": {"compatibility": [{"properties": {"legacyRendering": B(False)}}]},
            "visualContainerObjects": vco(show_title=False, alt=alt, transparent=True, padding=0),
            "drillFilterOtherVisuals": True}


def textbox(paragraphs, alt=None):
    """paragraphs: lista de listas de (texto, estilo) ; estilo: dict con fontFamily, fontSize, color, fontWeight."""
    pars = []
    for p in paragraphs:
        align = "left"
        runs = []
        for item in p:
            if isinstance(item, str) and item.startswith("align:"):
                align = item.split(":", 1)[1]
                continue
            txt, st = item
            runs.append({"value": txt, "textStyle": st})
        pars.append({"textRuns": runs, "horizontalTextAlignment": align})
    v = {"visualType": "textbox", "objects": {"general": [{"properties": {"paragraphs": pars}}]},
         "visualContainerObjects": vco(show_title=False, alt=alt, transparent=True), "drillFilterOtherVisuals": True}
    return v


def shape(fill, tile="rectangle", radius=None, transparency=0, alt=None):
    sh = {"tileShape": S(tile)}
    if radius is not None:
        sh["rectangleRoundedCurve"] = I(radius)
    return {"visualType": "shape",
            "objects": {"shape": [{"properties": sh}],
                        "fill": [{"properties": {"show": B(True), "fillColor": C(fill), "transparency": D(transparency)}, "selector": {"id": "default"}}],
                        "outline": [{"properties": {"show": B(False)}, "selector": {"id": "default"}}]},
            "visualContainerObjects": vco(show_title=False, alt=alt, transparent=True),
            "drillFilterOtherVisuals": True}


def image(resource_name, display_name, alt):
    return {"visualType": "image",
            "objects": {"image": [{"properties": {
                "sourceType": S("image"),
                "sourceFile": {"image": {"name": S(display_name),
                                         "url": {"expr": {"ResourcePackageItem": {"PackageName": "RegisteredResources", "PackageType": 1, "ItemName": resource_name}}},
                                         "scaling": S("Fit")}}}}]},
            "visualContainerObjects": vco(show_title=False, alt=alt, transparent=True),
            "drillFilterOtherVisuals": True}


def page_navigator(alt):
    return {"visualType": "pageNavigator",
            "objects": {"layout": [{"properties": {"orientation": D(1), "cellPadding": D(8)}}],
                        "pages": [{"properties": {"showHiddenPages": B(False), "showTooltipPages": B(False)}}]},
            "visualContainerObjects": vco(show_title=False, alt=alt, transparent=True),
            "drillFilterOtherVisuals": True}


def slicer_dropdown(ent, prop, header, sync, alt):
    return {"visualType": "slicer",
            "query": {"queryState": {"Values": role(pc(ent, prop, active=True))}},
            "objects": {"data": [{"properties": {"mode": S("Dropdown")}}],
                        "selection": [{"properties": {"singleSelect": B(False), "selectAllCheckboxEnabled": B(True)}}],
                        "general": [{"properties": {"selfFilterEnabled": B(True)}}],
                        "header": [{"properties": {"show": B(True), "text": S(header)}}]},
            "visualContainerObjects": vco(show_title=False, alt=alt, transparent=True),
            "syncGroup": {"groupName": sync, "fieldChanges": True, "filterChanges": True},
            "drillFilterOtherVisuals": True}


def slicer_botones(ent, prop, title, alt, default=None, single=True, sync=None, columns=None, rows=1, field_parameter=False):
    objs = {"selection": [{"properties": {"singleSelect": B(single), "strictSingleSelect": B(single)}}]}
    if default:
        objs["general"] = [{"properties": {"filter": {"filter": filtro_in(ent, prop, default)}}}]
    projection = pc(ent, prop, active=True)
    v = {"visualType": "advancedSlicerVisual",
         "query": {"queryState": {"Values": role(projection)}},
         "objects": objs,
         "visualContainerObjects": vco(title=title, alt=alt, transparent=True) if title else vco(show_title=False, alt=alt, transparent=True),
         "drillFilterOtherVisuals": True}
    if sync:
        v["syncGroup"] = {"groupName": sync, "fieldChanges": True, "filterChanges": True}
    return v


def boton(texto, alt, accion=None, destino=None, transparente=False):
    objs = {"text": [{"properties": {"show": B(True)}},
                     {"properties": {"text": S(texto), "fontColor": C("#1E7B45"), "fontSize": D(10),
                                     "bold": B(True), "horizontalAlignment": S("center")}, "selector": {"id": "default"}}],
            "fill": [{"properties": {"show": B(True)}},
                     {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(0)}, "selector": {"id": "default"}},
                     {"properties": {"fillColor": C("#E6F2EA"), "transparency": D(0)}, "selector": {"id": "hover"}}],
            "outline": [{"properties": {"show": B(True)}},
                        {"properties": {"lineColor": C("#1E7B45"), "weight": D(1)}, "selector": {"id": "default"}}],
            "shape": [{"properties": {"roundEdge": D(6)}, "selector": {"id": "default"}}]}
    if transparente:
        objs = {"text": [{"properties": {"show": B(False)}}],
                "fill": [{"properties": {"show": B(True)}},
                         {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(100)}, "selector": {"id": "default"}},
                         {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(88)}, "selector": {"id": "hover"}},
                         {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(80)}, "selector": {"id": "press"}}],
                "outline": [{"properties": {"show": B(False)}}],
                "shape": [{"properties": {"roundEdge": D(12)}, "selector": {"id": "default"}}]}
    v = {"visualType": "actionButton", "objects": objs,
         "visualContainerObjects": vco(show_title=False, alt=alt), "drillFilterOtherVisuals": True}
    if accion:
        link = {"show": B(True), "type": S(accion)}
        if accion == "PageNavigation":
            link["navigationSection"] = S(destino)
        if accion == "Bookmark":
            link["bookmark"] = S(destino)
        v["visualContainerObjects"]["visualLink"] = [{"properties": link}]
    return v


def chart(vtype, query, objects=None, vcobj=None, sort=None, extra=None):
    v = {"visualType": vtype, "query": {"queryState": query}, "objects": objects or {},
         "visualContainerObjects": vcobj or {}, "drillFilterOtherVisuals": True}
    if sort:
        v["query"]["sortDefinition"] = {"sort": sort}
    if extra:
        v.update(extra)
    return v


def sort_col(ent, prop, direction="Ascending"):
    return {"field": col(ent, prop), "direction": direction}


def sort_meas(name, direction="Descending"):
    return {"field": meas(name), "direction": direction}


# ---------- escritura ----------
def write_page(pages_dir, folder, page, visuals):
    pdir = os.path.join(pages_dir, folder)
    if os.path.isdir(pdir):
        shutil.rmtree(pdir)
    os.makedirs(os.path.join(pdir, "visuals"))
    with open(os.path.join(pdir, "page.json"), "w", encoding="utf-8") as f:
        json.dump(page, f, ensure_ascii=False, indent=2)
    names = set()
    for v in visuals:
        assert v["name"] not in names, v["name"]
        names.add(v["name"])
        vdir = os.path.join(pdir, "visuals", v["name"])
        os.makedirs(vdir)
        with open(os.path.join(vdir, "visual.json"), "w", encoding="utf-8") as f:
            json.dump(v, f, ensure_ascii=False, indent=2)
    return len(visuals)
