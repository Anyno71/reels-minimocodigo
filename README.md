# Reels automáticos de @minimocodigo

- `engine/`: motor de video (plantillas 1 suspenso, 2 explicativo, 3 personajes).
- `queue.json`: cola de publicaciones (fecha en hora de El Salvador, horario `noon` 12:00, `evening` 20:30, `night` 22:00).
- `publish.py` + `.github/workflows/publish.yml`: publica en Instagram y avisa abriendo un issue.
- Secreto necesario: `COMPOSIO_API_KEY`.
