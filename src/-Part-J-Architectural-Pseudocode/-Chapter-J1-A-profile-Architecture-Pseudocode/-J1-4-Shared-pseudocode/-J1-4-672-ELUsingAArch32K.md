##### ​J1.4.672 ELUsingAArch32K

##### J1.4.672 ELUsingAArch32K

<div>

    // ELUsingAArch32K()
    // =================
    readonly func ELUsingAArch32K(el : bits(2)) => (boolean, boolean)
    begin
        return ELStateUsingAArch32K(el, IsSecureBelowEL3());
    end;

</div>
