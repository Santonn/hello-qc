from qiskit.circuit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime.executor_sampler import Sampler
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

# ショット数
SHOTS = 100

# 量子回路の定義 
qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)

# IBMアカウントのロード
service = QiskitRuntimeService()

# バックエンドの取得
backend = service.backend("ibm_fez")

# 量子回路のトランスパイル
pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
isa_qc = pm.run(qc)

# IBMの量子コンピュータ実機へジョブの提出
sampler = Sampler(mode=backend, options={"default_shots": SHOTS})
job = sampler.run([(isa_qc)])