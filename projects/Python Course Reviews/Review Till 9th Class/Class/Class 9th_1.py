class Cpu():
    def __init__(self, brand, model, cores, cache):
        self.brand = brand
        self.model = model
        self.cores = cores
        self.cache = cache

cpu1 = Cpu("AMD", "Ryzen7", 8, "Total L3 Cache 32 MB")
print(f"cpu1.brand : {cpu1.brand} --- cpu1.model : {cpu1.model} --- cpu1.cores : {cpu1.cores} --- cpu1.cache : {cpu1.cache}")
cpu2 = Cpu("Intel", "Core i9-10900K", 10, "--")
print(f"cpu2.brand : {cpu2.brand} --- cpu2.model : {cpu2.model} --- cpu2.cores : {cpu2.cores} --- cpu2.cache : {cpu2.cache}")
