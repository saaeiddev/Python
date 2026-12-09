class Smart_Phone():
    def __init__(self, mobile_name, mobile_cpu, mobile_cpu_cores, mobile_camera):
        self.mobile_name = mobile_name
        self.mobile_cpu = mobile_cpu
        self.mobile_cpu_cores = mobile_cpu_cores
        self.mobile_camera = mobile_camera

Mobile_1 = Smart_Phone("Samsung Galaxy A70", "Qualcomm", 8, "samsung")

print(f"Mobile_1.mobile_name : {Mobile_1.mobile_name} --- Mobile_1.mobile_cpu : {Mobile_1.mobile_cpu} --- Mobile_1.mobile_cpu_cores : {Mobile_1.mobile_cpu_cores} --- Moble_1.mobile_camera : {Mobile_1.mobile_camera}")
