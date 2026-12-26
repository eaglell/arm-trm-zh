##### ​J1.4.536 EL2Enabled

##### J1.4.536 EL2Enabled

<div>

    // EL2Enabled()
    // ============
    // Returns TRUE if EL2 is present and executing
    // - with the PE in Non-secure state when Non-secure EL2 is implemented, or
    // - with the PE in Realm state when Realm EL2 is implemented, or
    // - with the PE in Secure state when Secure EL2 is implemented and enabled, or
    // - when EL3 is not implemented.
    readonly func EL2Enabled() => boolean
    begin
        var scr_ns : bit;
        if HaveEL(EL3) then
            if ELUsingAArch32(EL3) then
                scr_ns = SCR().NS;
            else
                scr_ns = SCR_EL3().NS;
            end;
        end;
        return HaveEL(EL2) && (!HaveEL(EL3) || scr_ns == ‘1’ || IsSecureEL2Enabled());
    end;

</div>
