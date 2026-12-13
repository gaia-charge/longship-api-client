from enum import Enum


class TariffDistributionGetDtoDistributionSource(str, Enum):
    CPO = "Cpo"
    MSP = "Msp"

    def __str__(self) -> str:
        return str(self.value)
