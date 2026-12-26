##### ​J1.4.669 ELStateUsingAArch32

##### J1.4.669 ELStateUsingAArch32

<div>

    // ELStateUsingAArch32()
    // =====================
    readonly func ELStateUsingAArch32(el : bits(2), secure : boolean) => boolean
    begin
        // See ELStateUsingAArch32K() for description. Must only be called in circumstances where
        // result is valid (typically, that means ‘el IN {EL1,EL2,EL3}’).
        let (known, aarch32) : (boolean, boolean) = ELStateUsingAArch32K(el, secure);
        assert known;
        return aarch32;
    end;

</div>
