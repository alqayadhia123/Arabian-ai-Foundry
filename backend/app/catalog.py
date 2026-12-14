"""Platform-owned lifecycle metadata; no upstream notebook code is included."""
from typing import TypedDict

class Stage(TypedDict):
    id: str
    order: int
    name: str
    name_ar: str
    description: str
    status: str

STAGES: list[Stage] = [
    {"id": "data", "order": 1, "name": "Data", "name_ar": "البيانات", "description": "Collect, validate, clean, deduplicate, label, and govern datasets.", "status": "planned"},
    {"id": "pretrain", "order": 2, "name": "Pre-training & scale", "name_ar": "التدريب المسبق والتوسع", "description": "Plan and track foundation-model pre-training workloads.", "status": "planned"},
    {"id": "finetune", "order": 3, "name": "Fine-tuning", "name_ar": "الضبط الدقيق", "description": "Manage supervised fine-tuning and parameter-efficient adaptation.", "status": "planned"},
    {"id": "align-rl", "order": 4, "name": "Alignment & RL", "name_ar": "المواءمة والتعلم المعزز", "description": "Track preference optimization, alignment, and RL experiments.", "status": "planned"},
    {"id": "evaluate", "order": 5, "name": "Evaluation", "name_ar": "التقييم", "description": "Run reproducible quality, robustness, safety, and Arabic-language evaluations.", "status": "planned"},
    {"id": "compress", "order": 6, "name": "Compression", "name_ar": "الضغط والتكميم", "description": "Track quantization, pruning, distillation, and artifact validation.", "status": "planned"},
    {"id": "serve", "order": 7, "name": "Serving", "name_ar": "التقديم والتشغيل", "description": "Prepare inference endpoints, deployment profiles, and observability.", "status": "planned"},
    {"id": "local-edge", "order": 8, "name": "Local & edge", "name_ar": "التشغيل المحلي والطرفي", "description": "Assess local runtimes and resource-constrained edge deployment.", "status": "planned"},
]
