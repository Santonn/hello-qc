import qiskit_ibm_runtime import QiskitRuntimeService

# 任意オプション
# overwrite: 上書き（true/false）
# name: アカウントのラベル（str）
# set_as_default: デフォルトにするか（true/false）
QiskitRuntimeService.save_account(
    token="Your API key here",
    instnace="Your CRN here",
)