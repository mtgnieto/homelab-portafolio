# Tailscale · Administración remota

[Portada](../../README.md)

Tailscale se instaló en el host para mantener el acceso a SSH aunque Docker deje de funcionar. En la Raspberry se utilizó `--accept-dns=false` para conservar la configuración de su resolvedor. Se mantuvo OpenSSH. No se configuró la placa como nodo de salida ni como router de subred.

| Servicio | Entrada en la red privada | Destino en la Raspberry |
|---|---|---|
| Beszel | HTTPS 443 | HTTP local 8090 |
| Pi-hole | HTTPS 8443, ruta `/admin/` | HTTP local 8080 |

## Comprobaciones

```bash
systemctl is-active tailscaled
sudo tailscale serve status
```

Verificar que las dos entradas indican `tailnet only`. Ocultar los nombres de máquina y de dominio antes de compartir la salida. Desde el móvil, activar la VPN y probar el acceso fuera del Wi-Fi habitual. Ambos paneles funcionaron en la prueba de usuario. Para comprobar los permisos también hay que revisar quién forma parte de la red privada y sus reglas de acceso.

## Límites

- Serve respeta las políticas de la red privada. No garantiza por sí solo que solo una persona pueda abrir los paneles. Mantener el inicio de sesión propio de cada aplicación.
- Los nombres incluidos en certificados HTTPS pueden quedar en registros públicos de transparencia.
- Vigilar la caducidad de la autenticación del equipo. Conservar una vía local de recuperación.
- No se incluyen claves, enlaces de alta ni una copia de la identidad del nodo.

[Referencia de Serve](https://tailscale.com/docs/features/tailscale-serve) · [Certificados](https://tailscale.com/docs/how-to/set-up-https-certificates)
