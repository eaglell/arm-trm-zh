##### ​J1.4.671 ELUsingAArch32

##### J1.4.671 ELUsingAArch32

<div>

    // ELUsingAArch32()
    // ================
    readonly func ELUsingAArch32(el : bits(2)) => boolean
                                         recurselimit 1
    begin
        return ELStateUsingAArch32(el, IsSecureBelowEL3());
    end;

</div>
