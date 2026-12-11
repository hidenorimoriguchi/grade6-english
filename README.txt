Grade 6 English Challenge
1. GitHubで新しいPublic repository grade6-english を作成。
2. このフォルダの index.html, data.js, pdf フォルダをアップロード。
   teacher-key.pdf は教員用なので公開しないでください。
3. Settings > Pages > Deploy from a branch > main / (root) > Save。
4. 公開URLを開いて音声・採点を確認。
5. レベル別URL: 公開URL?level=1 / ?level=2 / ?level=3
   テストURL: 公開URL?level=1&test=A など（各レベルA/B）。
6. QRコードは公開URL確定後に作成。generate_qr.py にURLを渡すと印刷用PDFを生成できます。
   Python環境に reportlab と qrcode が必要です。
注意：音声はブラウザの英語読み上げ。端末によって品質が異なります。
練習テストは学習済みモデル文を再利用した到達度確認です。正式な英検模試ではありません。
成績や氏名は送信・保存しません。公開ソースから解答を閲覧できるため厳密な試験には不向きです。
