# hello-qiskit
Qiskitを用いてIBMの量子コンピュータ実機を動かすための最小サンプルスクリプト

## 利用手順
1. IBM Quantum PlatformからAPIキーとCRNを取得
2. 取得したAPIキーとCRNを使って`00_setup.py`を実行
3. ショット数と実行したい量子回路を設定して`01_submit.py`を実行
4. IBM Quantum Platformでジョブの完了を確認し、ジョブIDを取得
5. 取得したジョブIDを設定して`02_fetch.py`を実行