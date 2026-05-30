from core.optimizer_factory import get_optimizer

optimizer = get_optimizer(
    "EQUAL_WEIGHT"
)

print(optimizer)