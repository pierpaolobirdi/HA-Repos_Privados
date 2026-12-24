# Repos Privados

Instala y actualiza en Home Assistant integraciones personalizadas que están en **repositorios privados de GitHub**, con un solo token de solo lectura. El Marketplace solo admite repositorios públicos.

- Una entidad de actualización por integración, en **Configuración → Sistema → Actualizaciones**, con las notas de cada versión.
- Comprueba si hay versiones nuevas cada 6 horas, o al momento con el botón **Buscar actualizaciones**.
- Revisa cada descarga antes de tocar nada y cambia la versión de una vez. Si se corta a medias, recupera la anterior.
- Avisa 30 días antes de que caduque el token.
- Puede adoptar una integración ya instalada sin desinstalarla ni perder su configuración.

Necesita Home Assistant 2026.10 o posterior.

## Instalar

1. En el Marketplace, abre **Repositorios personalizados** y añade `https://github.com/pierpaolobirdi/HA-Repos_Privados` como integración. Instala **Repos Privados**.
2. Reinicia Home Assistant.
3. En **Configuración → Dispositivos y servicios**, pulsa **Añadir integración** y elige **Repos Privados**.

## Crear el token

En GitHub, crea un [token específico (fine-grained)](https://github.com/settings/personal-access-tokens/new):

1. **Resource owner:** tu cuenta.
2. **Expiration:** hasta un año.
3. **Repository access:** *Only select repositories*, y elige los repositorios que quieras instalar.
4. **Permissions:** *Repository permissions* → **Contents**: *Read-only*. Nada más.

Pégalo solo en Home Assistant. Para instalar más adelante otro repositorio, añádelo al mismo token en GitHub.

## Añadir un repositorio

En **Repos Privados**, pulsa **Añadir repositorio** y elígelo de la lista.

- Si la integración no está instalada, se instala la última versión y aparece un aviso en **Reparaciones** para reiniciar.
- Si ya está instalada, te pide confirmación para adoptarla. No cambia ni desinstala nada: solo sus próximas actualizaciones vendrán de ahí. Desde entonces, actualízala solo con Repos Privados.

## Actualizar

Cuando hay una versión nueva, aparece en **Configuración → Sistema → Actualizaciones**. Al instalarla cambian los archivos, pero Home Assistant sigue con la versión anterior hasta que lo reinicias: el aviso para hacerlo sale en **Reparaciones**.

Si la versión nueva contiene una integración distinta de la que se sigue, no se instala y se conserva la que había.

## Volver a una versión anterior

En **Configuración → Herramientas → Acciones**:

```yaml
action: update.install
target:
  entity_id: update.ejemplo
data:
  version: "1.2.0"
```

Reinicia Home Assistant después.

## Renovar el token

Cuando aparezca el aviso, abre el token en GitHub, pulsa **Regenerate token** y pega el nuevo en el aviso. También se puede cambiar en cualquier momento con **Reconfigurar**.

Si el token caduca, las integraciones instaladas siguen funcionando. Solo dejan de llegar actualizaciones.

## Qué necesita cada repositorio

- Versiones (*releases*) en GitHub con etiqueta `v1.2.3` o `1.2.3`, igual que `version` en `manifest.json`.
- Una sola integración en `custom_components/<dominio>/`.
- Opcionalmente, `hacs.json` con `content_in_root`, `zip_release` y `filename`, `persistent_directory` u `homeassistant`.

No se instala una descarga de más de 50 MB, ni una integración de más de 200 MB descomprimida.

## Seguridad

- El token se guarda en la configuración de Home Assistant sin cifrar, como los de otras integraciones, así que también va en sus copias de seguridad. Solo se envía a `api.github.com`.
- Una integración tiene acceso completo a Home Assistant. Añade solo repositorios de confianza.
- Los diagnósticos no incluyen el token, la cuenta ni los nombres de los repositorios.

## Quitar

Al quitar un repositorio o el token dejan de llegar actualizaciones, pero las integraciones instaladas no se borran.

## Origen y licencia

Basado en [Private Repositories](https://github.com/homeloom/ha-private-repositories), de The homeloom contributors. Licencia [MIT](LICENSE).
