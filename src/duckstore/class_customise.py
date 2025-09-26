from ducktools.classbuilder import MethodMaker, GeneratedCode
from ducktools.classbuilder.prefab import get_attributes


def as_config_generator(cls: type, funcname: str = "as_config") -> GeneratedCode:
    attribs = get_attributes(cls)

    attrib_return = ", ".join(
        f"{k.upper()!r}: self.{k}"
        for k, v in attribs.items()
        if v.serialize
    )

    code = (
        f"def {funcname}(self):\n"
        f"    return {{{attrib_return}}}"
    )

    return GeneratedCode(code, {})


as_config_maker = MethodMaker("as_config", as_config_generator)
