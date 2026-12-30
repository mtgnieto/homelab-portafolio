# Recuperación · Diseño pendiente

[Portada](../README.md)

**Estado:** Restic y Rclone instalados. Existe un archivo local de Pi-hole anterior a la activación del DHCP. No se ha verificado que permita recuperar el estado actual. La integración con Google Drive queda en pausa.

## Inventario

| Incluir en una copia protegida | Tratamiento pendiente |
|---|---|
| Pi-hole y sus reglas de DNS/DHCP | Exportar configuración, revisar alcance del histórico y verificar la importación |
| Datos de Beszel y estado del agente | Usar la copia integrada del Hub o detener el Hub para obtener una copia consistente |
| Definiciones de Compose y parámetros privados | Guardar versiones reales y secretos cifrados fuera de Git |
| Perfiles de red y parámetros de arranque | Revisar identificadores del nuevo medio al restaurar |
| Configuración de acceso remoto | Documentar una nueva autorización, sin clonar la identidad activa |

Excluir sockets, interfaces virtuales, cachés y el propio destino de respaldo. Restaurar los permisos y propietarios necesarios. Guardar la clave de recuperación fuera de la Raspberry y del repositorio de copias.

## Criterios para considerar operativa una copia

- [ ] Primer respaldo cifrado en un destino físicamente independiente.
- [ ] Verificación de integridad y restauración en un directorio vacío.
- [ ] Ensayo del servidor restaurado en una LAN aislada. Evitar dos DHCP en la red de casa.
- [ ] Comprobar DNS, persistencia, acceso administrativo, históricos y alertas.
- [ ] Medir tiempo de recuperación y antigüedad de los datos recuperados.
- [ ] Programar rotación y avisos solo tras comprobar una recuperación completa.

Propuesta inicial: siete copias diarias, cuatro semanales y tres mensuales. Revisar la retención según el crecimiento real. El pendrive anterior sigue siendo un medio de rescate y queda fuera de las pruebas de escritura.

[Copias del Hub](https://beszel.dev/guide/hub-installation) · [Repositorios Restic](https://restic.readthedocs.io/en/stable/030_preparing_a_new_repo.html)
