class Mobile(): # Mobile Or SmartPhone
    def __init__(self, name, series, model, display_type, resolution, camera, cpu, ram, storage, os):
        self.name = name
        self.series = series
        self.model = model
        self.display_type = display_type
        self.resolution = resolution
        self.camera = camera
        self.cpu = cpu
        self.ram = ram
        self.storage = storage
        self.os = os

mobile1 = Mobile("Fold", "Galaxy", "Foldz", "Foldable Dynamic AMOLED, HDR10+", "1536 x 2152 pixels (~362 ppi density)", "12 MP, f/1.5-2.4, 27mm (wide), 1/2.55", "1.4µm, Dual Pixel PDAF, OIS", "octa-core Qualcomm Snapdragon 855 processor", "12GB", "512GB", "Android 9.0 Pie")
print(mobile1)


