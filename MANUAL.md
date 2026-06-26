# 掲示板アプリ 使用マニュアル
## 目次
- １．このアプリについて
- ２．事前準備
- ３．基本的な使い方  
　　３-１．掲示板の投稿一覧の見方  
　　３-２．新規投稿の方法  
　　３-３．投稿の詳細の見方  
　　３-４．投稿の編集方法  
　　３-５．投稿の削除方法  
　　３-６．返信の方法  
- ４．画面サイズ切り替え方法
- ５．困った時は
## １．このアプリについて
本アプリは、記事の投稿とその閲覧、投稿ごとの編集・削除・返信機能を有した掲示板アプリです。  
本アプリは、2026年度「Pythonフレームワーク研修」の一環として、PythonのWebフレームワーク「Flask」の基礎習得と、Gitを用いたチーム開発の実践を目的として開発されました。

## ２．事前準備
本アプリを起動し、使用するためのコマンドの流れは下記の通りです。

### 各種実行時のコマンド
仮想環境の起動
```bash
source venv/Scripts/activate
```

依存関係のインストール
```bash
pip install -r requirement.txt
```

flask の起動
```bash
python app.py
```

ブラウザで `http://127.0.0.1:5000` にアクセスします。

仮想環境の終了（使用後）
```bash
deactivate
```

## ３．基本的な使い方
### ３-１．掲示板の投稿一覧の画面の見方
<img width="1366" height="605" alt="スクリーンショット (9)-3" src="https://github.com/user-attachments/assets/cfece0c8-3da5-4aa5-b9ef-759f4e75eb34" />  

**①投稿番号**：投稿された順番に割り当てられる番号が表示されます。投稿が削除されると番号が詰められます。  
**②ユーザー名**：ユーザーが表示名として登録した名前が表示されます。  
**③投稿日時**：投稿時点の日時が表示されます。  
**④ID**：ユーザーのIDが表示されます。IDは自動で設定されます。  
**⑤投稿タイトル**：ユーザーが登録したタイトルが表示されます。  
**⑥投稿詳細**：ユーザーが登録した投稿内容の詳細が表示されます。  
**⑦ページ番号**：全体のページ数と現在のページ数が表示されます。  
**⑧投稿ボタン**：ボタンを押下すると新規投稿画面へ遷移します。カーソルを合わせると　<img width="30" height="30" alt="+ボタン" src="https://github.com/user-attachments/assets/e2b29d1d-1b09-4c46-b0d0-5ed8f863f090" />　から　<img width="75" height="30" alt="投稿ボタン２" src="https://github.com/user-attachments/assets/cf67f8e2-d9de-43e3-acf4-9ab6aec1c260" />　へと表示が変化します。

### ３-２．新規投稿の方法
**手順１**  
　投稿一覧画面の投稿ボタンを押下すると、新規投稿画面へ遷移します。  
　画面上部に表示されている「← キャンセル（投稿一覧へ戻る）」を選択すると新規投稿をキャンセルし、投稿一覧へ戻ります。 
<img width="1366" height="605" alt="スクリーンショット (1)-2" src="https://github.com/user-attachments/assets/2cc29b4b-a92f-4ceb-82bd-5a909e01123c" />  

**手順２**  
　投稿したい表示名、タイトル、詳細を各フィールドにそれぞれ入力します。  
　表示名を入力せずに投稿を行うと「匿名」として投稿ができます。タイトルと詳細は必須項目です。  
<img width="1366" height="607" alt="スクリーンショット (10)" src="https://github.com/user-attachments/assets/06644fb9-471a-4c85-af31-e39d97d9f691" />  

**手順３**  
　投稿内容の入力が完了したら画面右下にある　<img width="66" height="30" alt="投稿ボタン" src="https://github.com/user-attachments/assets/ca0d524b-3b36-4833-867c-33b65f78f02f" />　を押下します。  
 
### ３-３．投稿の詳細の見方
投稿一覧画面で各投稿の「投稿タイトル」または「投稿詳細」を押下すると、その投稿の詳細画面へ遷移します。  
<img width="1366" height="606" alt="スクリーンショット (9)-4" src="https://github.com/user-attachments/assets/4a9a43a6-3fa1-41e9-bbb3-8f5e5adce0c9" />  

<img width="1240" height="656" alt="スクリーンショット" src="https://github.com/user-attachments/assets/fb74bd63-d65e-46b2-9b6f-a0752232113c" />  

画面上部に表示されている「← 投稿一覧へ戻る」を選択すると投稿一覧へ戻ります。

### ３-４．投稿の編集方法
**手順１**  
　投稿一覧画面で編集を行いたい投稿の「投稿タイトル」または「投稿詳細」を押下し、その投稿の詳細画面へ遷移します。    
**手順２**  
　詳細画面の右上にある　<img width="46" height="30" alt="編集ボタン" src="https://github.com/user-attachments/assets/e1726de4-2b56-454c-9645-87f86830ab2c" />　を押下します。  
<img width="1240" height="656" alt="スクリーンショット-4" src="https://github.com/user-attachments/assets/b29a70c2-60a5-4254-9f10-6a2b0aed1d76" />  

**手順３**  
　元の投稿内容から変更を行いたい箇所を編集します。  
　画面上部に表示されている「← 投稿一覧へ戻る」を選択すると投稿一覧へ、「← この投稿の詳細へ戻る」を選択するとその投稿の詳細画面へ戻ります。  

<img width="1366" height="606" alt="スクリーンショット (8)-2" src="https://github.com/user-attachments/assets/c55e8c7a-8b53-45e5-9c1d-facd445322f9" />  

**手順４**  
　投稿内容の編集が完了したら画面右下にある　<img width="66" height="30" alt="投稿ボタン" src="https://github.com/user-attachments/assets/155f29a4-b7a3-49a8-99ec-2514c0dcd640" />　を押下します。  

### ３-５．投稿の削除方法
**手順１**  
　投稿一覧画面で削除したい投稿の「投稿タイトル」または「投稿詳細」を押下し、その投稿の詳細画面へ遷移します。    
**手順２**  
　詳細画面の右上にある　<img width="46" height="30" alt="削除ボタン" src="https://github.com/user-attachments/assets/6d789b9b-7a13-43dd-af1a-3a1d7336c8e7" />　を押下します。  
<img width="1240" height="656" alt="スクリーンショット-5" src="https://github.com/user-attachments/assets/86260436-1bf5-4aca-aa90-85afd94ddd50" />  

**手順３**  
　削除確認画面が表示されます。  
　そのまま削除を行う場合は　<img width="46" height="30" alt="削除ボタン" src="https://github.com/user-attachments/assets/33c1476e-8756-4732-ac14-b810528b2617" />　を押下します。  
　<img width="58" height="30" alt="閉じるボタン" src="https://github.com/user-attachments/assets/49333888-f9d1-4c9a-a1e6-51a202346dc9" />　を押下すると削除をキャンセルし、投稿の詳細画面へ戻ります。

<img width="1366" height="604" alt="スクリーンショット (6)-2" src="https://github.com/user-attachments/assets/1a2a701f-2a43-4cf4-9474-02d0e676c00e" />  

### ３-６．返信の方法
**手順１**  
　投稿一覧画面で返信を行いたい投稿の「投稿タイトル」または「投稿詳細」を押下し、その投稿の詳細画面へ遷移します。    
**手順２**  
　「新しい返信を投稿」欄で返信として投稿したい表示名、メッセージ内容を各フィールドにそれぞれ入力します。  
　表示名を入力せずに投稿を行うと「匿名」として返信ができます。メッセージ内容は必須項目です。  

<img width="1240" height="656" alt="スクリーンショット-2" src="https://github.com/user-attachments/assets/314c9ddf-90be-4c55-9d9f-e8773df53a83" />  

**手順３**  
　投稿内容の入力が完了したら画面左下にある　<img width="65" height="30" alt="送信ボタン" src="https://github.com/user-attachments/assets/59cf791f-4b2c-4b85-8710-a4e87ac7d1d7" />　を押下します。 

<img width="1240" height="655" alt="スクリーンショット-3" src="https://github.com/user-attachments/assets/5d4d057b-40b3-4240-bdf9-ccbed076ae9f" />  

## ４．画面サイズ切り替え方法
**手順１**  
　キーボードの**F12キー**を押下します。  
**手順２**  
　ブラウザ上に開発者用ツールが表示されます。  
 <img width="1366" height="606" alt="スクリーンショット (11)" src="https://github.com/user-attachments/assets/722b53a4-9a8a-4858-a1de-9c0ff6054bf3" />  
 
**手順３**  
　ツール画面左上にある　<img width="23" height="23" alt="切り替えボタン" src="https://github.com/user-attachments/assets/8482c313-37dd-4535-9515-d1b3f172712b" />　を押下します。  
<img width="1366" height="606" alt="スクリーンショット (11)-2" src="https://github.com/user-attachments/assets/5aed2aae-fff2-4739-97a0-2cd786c97421" />  

　画面がスマートフォンのサイズに切り替わります。  
　再度押下するとパソコンのサイズに戻ります。 
<img width="1366" height="605" alt="スクリーンショット (12)" src="https://github.com/user-attachments/assets/12c5adfb-f24e-4134-bf75-673842041034" />  

　画面左上にある「Dimensions」のドロップダウンリスト（プルダウンリスト）から機種の選択ができます。  
<img width="1366" height="604" alt="スクリーンショット (13)-2" src="https://github.com/user-attachments/assets/96ecb20d-749a-4a3a-aca4-ed7e2983a1bb" />  

## ５．困った時は
本マニュアルを読んでも解決しない場合や、アプリが起動しない、エラーが発生するなどの問題が発生した場合は、GitHub Issuesによる投稿にてご報告ください。
