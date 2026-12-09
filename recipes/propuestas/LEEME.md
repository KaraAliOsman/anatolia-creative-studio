# Propuestas de recetas (generadas con Haiku, sin render)

- `<receta>.json`: propuesta y crítica de cada receta. Tus recetas originales en `recipes/` no se tocaron.
- `pro_textos_propuesto.json`: textos y cierre propuestos, en el formato que espera el motor. Para usarlos hay que pasarlos a `recipes/pro_textos.json`.
- `validacion.json`: resultado de validar cada propuesta (duración, bloques de texto, claves sin índice y política de personas).

## Estado
- Política de personas: pasa en todas las claves que están en el índice.
- Claves sin índice: 14 únicas, todas con mp4 en `raw/`. `render_pro.py` falla con ellas hasta que el índice las tenga.
- Los textos y el cierre de la propuesta no los lee `render_pro.py`; hay que pasarlos a `pro_textos.json`.
- Todas las críticas dicen "corregir", sobre todo por lo anterior.
