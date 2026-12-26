##### ​J1.4.260 IsVirtualSErrorPending

##### J1.4.260 IsVirtualSErrorPending

<div>

    // IsVirtualSErrorPending()
    // ========================
    // Return TRUE if a virtual SError exception is pending.
    readonly func IsVirtualSErrorPending() => boolean
    begin
        if ELUsingAArch32(EL2) then
            return HCR().VA == ‘1’;
        else
            return HCR_EL2().VSE == ‘1’;
        end;
    end;

</div>
