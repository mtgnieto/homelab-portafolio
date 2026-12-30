# Evolución del homelab

[Portada](README.md)

## Comprobado en el equipo

- [x] Arranque independiente desde la microSD.
- [x] Perfil Ethernet con dirección manual después de reiniciar.
- [x] Resolución y filtrado DNS desde un cliente.
- [x] Memoria por contenedor, panel Beszel y aviso de Telegram.
- [x] Acceso a los dos paneles desde el móvil mediante Tailscale.

## Próxima revisión

- [ ] Documentar una concesión nueva de DHCP, sin publicar identificadores.
- [ ] Revisar membresía, permisos y caducidad de dispositivos en la red privada.
- [ ] Limitar el acceso del agente a Docker y comprobar que conserva las métricas.
- [ ] Comparar los archivos de Compose desplegados con versiones de ejemplo sin secretos.
- [ ] Repetir la medición de red en series más largas y añadir tiempos de consulta DNS.
- [ ] Evaluar supervisión desde otro equipo.

## En pausa

La [automatización de copias](backups/README.md) y Google Drive quedan pendientes de una decisión sobre el destino y de una restauración supervisada.
