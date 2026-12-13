from enum import Enum


class TariffDistributionPostDtoDistributionSource(str, Enum):
    CPO = "Cpo"
    MSP = "Msp"

    def __str__(self) -> str:
        return str(self.value)
