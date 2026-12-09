# Screen Lock

App Android minimalista que **bloquea la pantalla** al abrirla usando el servicio de
accesibilidad (`GLOBAL_ACTION_LOCK_SCREEN`), por lo que al desbloquear siguen
funcionando la **huella dactilar y el reconocimiento facial** (a diferencia de
`DevicePolicyManager.lockNow()`, que exige PIN/patrón).

## Cómo funciona

1. La primera vez, activa el servicio en **Ajustes → Accesibilidad → Screen Lock**.
2. Al abrir la app, apaga la pantalla como si pulsaras el botón de encendido.
3. Después la app se cierra y su proceso termina (Android vuelve a enganchar el
   servicio de accesibilidad automáticamente).

No pide ningún permiso de red ni recopila datos. Solo usa el servicio de
accesibilidad para el bloqueo.

## Repo

Git https://github.com/ivancabaleiros/screen-lock.git

## Compilar

Requiere JDK 17 y Android SDK (platform 35, build-tools 35.0.0).

```bash
export ANDROID_SDK_ROOT=/ruta/al/android-sdk
./gradlew assembleRelease      # APK sin firmar
./gradlew bundleRelease        # AAB
```

Salidas:

- `app/build/outputs/apk/release/app-release-unsigned.apk`
- `app/build/outputs/bundle/release/app-release.aab`

Para instalar en un dispositivo, firma la APK con tu propia clave o usa
`adb install` con una build de depuración (`./gradlew installDebug`).

## Icono

`gen_icons.py` genera los iconos (`app/src/main/res/mipmap-*`) y
`icon-preview.png` (512×512) a partir de código Python + Pillow.

## Licencia

Apache-2.0. Ver [LICENSE](LICENSE).

## Publicar en F-Droid

1. Sube este proyecto a un repositorio público (GitHub/GitLab) y crea un tag
   (p. ej. `v1.2`).
2. Copia `f-droid/com.example.screenlock.yml` a un fork de
   [fdroiddata](https://gitlab.com/fdroid/fdroiddata) en `metadata/` y rellena
   `SourceCode`, `Repo`, `IssueTracker` y el `commit` del tag.
3. Abre un Merge Request. F-Droid compilará y firmará la app con su clave.
4. Opcional: añade capturas en `fastlane/metadata/android/<locale>/images/phoneScreenshots/`.

Notas:

- El `applicationId` actual es `com.example.screenlock`. Antes de publicar,
  cámbialo por uno de tu dominio (no debe coincidir con apps existentes).
- El repositorio **no** debe contener APK/AAB precompilados ni keystores.
