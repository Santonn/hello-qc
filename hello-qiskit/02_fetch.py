from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# 提出したジョブID
JOB_ID = ""

# IBMアカウントのロード
service = QiskitRuntimeService()

# 結果の取得
retrieved_job = service.job(JOB_ID)
result = retrieved_job.result()
counts = result[0].data.c.get_counts()

# 結果の出力
plot_histogram(counts)
plt.show()