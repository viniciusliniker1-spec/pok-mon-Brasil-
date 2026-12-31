set -e; cd "$(dirname "$0")"; J=/usr/lib/android-sdk/platforms/android-23/android.jar; unset JAVA_TOOL_OPTIONS; rm -rf out; mkdir -p out/c out/assets; cp -r ../app/public/. out/assets/
aapt package -f -M AndroidManifest.xml -S res -I $J -A out/assets --min-sdk-version 24 --target-sdk-version 30 -F out/a.apk
javac -nowarn -source 8 -target 8 -bootclasspath $J -d out/c src/br/pindorama/tresd/Tela.java 2>&1 | grep -v -i warning || true
(cd out && dalvik-exchange --dex --min-sdk-version=24 --output=classes.dex c && aapt add a.apk classes.dex >/dev/null)
zipalign -f 4 out/a.apk out/b.apk; [ -f chave.jks ] || keytool -genkeypair -keystore chave.jks -storepass pindorama3d -keypass pindorama3d -alias p -keyalg RSA -keysize 2048 -validity 20000 -dname "CN=Pindorama 3D" 2>/dev/null
apksigner sign --ks chave.jks --ks-pass pass:pindorama3d --out Pindorama-3D.apk out/b.apk; apksigner verify -v Pindorama-3D.apk | head -4; aapt dump badging Pindorama-3D.apk | head -3; aapt list Pindorama-3D.apk; ls -la Pindorama-3D.apk
