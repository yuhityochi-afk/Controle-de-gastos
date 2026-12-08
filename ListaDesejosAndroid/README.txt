LISTA DE DESEJOS - app Android (WebView)

COMO GERAR O APK
1. Instale o Android Studio (https://developer.android.com/studio).
2. File > Open e escolha esta pasta (ListaDesejosAndroid). Aguarde o "Gradle Sync".
3. Para testar: ligue o celular com Depuracao USB e clique em Run (triangulo verde).
4. Para gerar o APK: Build > Build Bundle(s) / APK(s) > Build APK(s).
   O arquivo fica em app/build/outputs/apk/debug/app-debug.apk -> copie para o celular e instale.

OBSERVACOES
- Requer Android 7.0 ou superior.
- O programa e o mesmo site: edite app/src/main/assets/index.html para alterar a interface.
- Seus dados ficam no proprio aparelho. Os dados do site no PC NAO vao sozinhos:
  no PC use "Exportar", mande o .json para o celular e use "Importar" no app.
- "Exportar" no app abre a tela "Salvar como": escolha a pasta (ex.: Downloads).
- A busca automatica de promocoes depende de internet.
