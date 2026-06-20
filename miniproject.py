import logging
from abc import ABC, abstractmethod

logging.basicConfig(
    filename="iot.log",
    level=logging.DEBUG,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

class BaseDevice(ABC):
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000

    def __init__(self, device_code, device_name):
        self.device_code = device_code
        self.device_name = device_name
        self.__operating_hours = 0

    @property
    def operating_hours(self):
        return self.__operating_hours

    def add_hours(self, hours):
        self.__operating_hours += hours

    @property
    def device_name(self):
        return self._name

    @device_name.setter
    def device_name(self, value):
        self._name = " ".join(value.strip().upper().split())

    @staticmethod
    def validate_device_code(device_code):
        return (
            len(device_code) == 10
            and device_code.startswith("IOT")
        )

    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost = new_cost

    @abstractmethod
    def track_performance(self):
        pass

    @abstractmethod
    def run_diagnostic(self):
        pass

    def __add__(self, other):
        logging.debug("__add__")

        if not isinstance(other, BaseDevice):
            raise TypeError("ERR-IOT-04")

        return self.operating_hours + other.operating_hours

    def __lt__(self, other):
        logging.debug("__lt__")

        if not isinstance(other, BaseDevice):
            raise TypeError("ERR-IOT-04")

        return self.operating_hours < other.operating_hours


class ProductionRobot(BaseDevice):
    def __init__(
        self,
        device_code,
        device_name,
        completed_products=0
    ):
        super().__init__(
            device_code,
            device_name
        )

        self.completed_products = completed_products

    def track_performance(self):
        logging.debug("robot track")

        if self.operating_hours == 0:
            return 0

        return round(
            self.completed_products /
            (self.operating_hours * 50) * 100,
            2
        )

    def run_diagnostic(self):
        logging.debug("robot diagnostic")

        if self.completed_products > 10000:
            logging.warning("robot maintenance")
            return "Can bao tri co khi"

        return "Robot an toan"


class ThermalSensor(BaseDevice):
    def __init__(
        self,
        device_code,
        device_name,
        current_temperature=25.0,
        safety_threshold=80.0
    ):
        super().__init__(
            device_code,
            device_name
        )

        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    def track_performance(self):
        logging.debug("sensor track")

        return round(
            abs(
                self.safety_threshold -
                self.current_temperature
            ),
            2
        )

    def run_diagnostic(self):
        logging.debug("sensor diagnostic")

        if self.current_temperature > self.safety_threshold:
            logging.warning("temperature exceeded")

            return (
                f"Nguy hiem "
                f"{self.current_temperature}C/"
                f"{self.safety_threshold}C"
            )

        return "Nhiet do an toan"


class HybridSmartActuator(
    ProductionRobot,
    ThermalSensor
):
    def __init__(
        self,
        device_code,
        device_name,
        completed_products=0,
        current_temperature=25.0,
        safety_threshold=80.0
    ):
        BaseDevice.__init__(
            self,
            device_code,
            device_name
        )

        self.completed_products = completed_products
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    def track_performance(self):
        oee = 0

        if self.operating_hours:
            oee = round(
                self.completed_products /
                (self.operating_hours * 50) * 100,
                2
            )

        temp_gap = round(
            abs(
                self.safety_threshold -
                self.current_temperature
            ),
            2
        )

        return (
            f"OEE:{oee}% "
            f"- Delta:{temp_gap}"
        )

    def run_diagnostic(self):
        result = []

        if self.completed_products > 10000:
            result.append("Bao tri Robot")

        if self.current_temperature > self.safety_threshold:
            result.append("Vuot nguong nhiet")

        if not result:
            return "Hybrid an toan"

        return " | ".join(result)


class MQTTEngineGateway:
    def process_stream(self, device):
        print(
            "[MQTT] Dang gui du lieu..."
        )

        print(
            f"Da gui {device.device_code}"
        )


class ERPReportGateway:
    def process_stream(self, device):
        print(
            "[ERP] Dang dong bo..."
        )

        print(
            f"Da dong bo {device.device_code}"
        )


def export_telemetry_data(
    data_gateway,
    device_object
):
    try:
        data_gateway.process_stream(
            device_object
        )

        print(
            "Duck Typing thanh cong"
        )

    except AttributeError:
        logging.error("ERR-IOT-05")

        print(
            "[Loi] (ERR-IOT-05): "
            "Xung dot kien truc!"
        )
        
def error_02():
    print(
        "[Loi] (ERR-IOT-02): "
        "Chua co thiet bi."
    )


def error_03():
    print(
        "[Loi] (ERR-IOT-03): "
        "Du lieu khong hop le."
    )


def create_device():
    print("1.Robot 2.Sensor 3.Hybrid")

    choice = input("Loai: ")

    while True:
        code = input("Ma: ")

        if BaseDevice.validate_device_code(
            code
        ):
            break

        print(
            "[Loi] (ERR-IOT-01): "
            "Ma khong hop le."
        )

    while True:
        name = input("Ten: ")

        if name.strip():
            break

    if choice == "1":
        device = ProductionRobot(
            code,
            name
        )

    elif choice == "2":

        threshold = float(
            input("Nguong: ")
        )

        device = ThermalSensor(
            code,
            name,
            25,
            threshold
        )

    elif choice == "3":

        threshold = float(
            input("Nguong: ")
        )

        device = HybridSmartActuator(
            code,
            name,
            0,
            25,
            threshold
        )

    else:
        print(
            "[Loi] (ERR-IOT-06): "
            "Lua chon khong hop le."
        )

        return None

    logging.info("create device")

    print(
        f"[Thanh cong]: {device.device_name}"
    )

    return device


def show_device(device):
    print(
        f"Loai: {type(device).__name__}"
    )

    print(
        f"Nha may: "
        f"{device.factory_name}"
    )

    print(
        f"Ma: {device.device_code}"
    )

    print(
        f"Ten: {device.device_name}"
    )

    print(
        f"Gio chay: "
        f"{device.operating_hours}"
    )

    if hasattr(
        device,
        "completed_products"
    ):
        print(
            f"San luong: "
            f"{device.completed_products}"
        )

    if hasattr(
        device,
        "current_temperature"
    ):
        print(
            f"Nhiet do: "
            f"{device.current_temperature}"
        )

    print(
        " -> ".join(
            cls.__name__
            for cls in type(device).__mro__
        )
    )


def update_device(device):
    try:
        hours = float(
            input("Gio moi: ")
        )

        if hours <= 0:
            raise ValueError

        device.add_hours(hours)

        if isinstance(
            device,
            ProductionRobot
        ):
            quantity = int(
                input("San pham moi: ")
            )

            if quantity < 0:
                raise ValueError

            device.completed_products += quantity

        if isinstance(
            device,
            ThermalSensor
        ):
            temp = float(
                input("Nhiet do: ")
            )

            device.current_temperature = temp

        print(
            "[Thanh cong]: "
            f"{device.track_performance()}"
        )

    except ValueError:
        logging.error("ERR-IOT-03")
        error_03()


def diagnostic(device):
    print(
        device.run_diagnostic()
    )

    print(
        f"Chi phi bao tri: "
        f"{device.base_maintenance_cost:,}"
    )


def compare_devices(
    current_device,
    devices_list
):
    if len(devices_list) < 2:
        print("Khong du thiet bi")
        return

    for d in devices_list:
        if d != current_device:
            print(
                d.device_code,
                d.device_name
            )

    code = input("Ma doi ung: ")

    target = None

    for d in devices_list:
        if d.device_code == code:
            target = d
            break

    if target is None:
        print("Khong tim thay")
        return

    try:
        if current_device < target:
            print("A it hao mon hon B")
        else:
            print("A hao mon hon B")

        print(
            f"Tong gio: "
            f"{current_device + target}"
        )

    except TypeError:
        print(
            "[Loi] (ERR-IOT-04): "
            "Sai kieu du lieu."
        )


def export_data(device):
    print("1.MQTT 2.ERP")

    choice = input("Chon: ")

    if choice == "1":
        gateway = MQTTEngineGateway()

    elif choice == "2":
        gateway = ERPReportGateway()

    else:
        print(
            "[Loi] (ERR-IOT-06): "
            "Lua chon khong hop le."
        )

        return

    export_telemetry_data(
        gateway,
        device
    )


def main():
    devices_list = []
    current_device = None

    while True:
        print(
            "\n1.Tao 2.Xem 3.Cap nhat "
            "4.Diagnostic 5.Overload "
            "6.Export 7.Thoat"
        )

        choice = input("Chon: ")

        if choice == "1":

            device = create_device()

            if device:
                devices_list.append(device)
                current_device = device

        elif choice == "2":

            if current_device is None:
                error_02()
            else:
                show_device(
                    current_device
                )

        elif choice == "3":

            if current_device is None:
                error_02()
            else:
                update_device(
                    current_device
                )

        elif choice == "4":

            if current_device is None:
                error_02()
            else:
                diagnostic(
                    current_device
                )

        elif choice == "5":

            if current_device is None:
                error_02()
            else:
                compare_devices(
                    current_device,
                    devices_list
                )

        elif choice == "6":

            if current_device is None:
                error_02()
            else:
                export_data(
                    current_device
                )

        elif choice == "7":
            print("Tam biet!")
            break

        else:
            print(
                "[Loi] (ERR-IOT-06): "
                "Lua chon khong hop le."
            )


if __name__ == "__main__":
    main()