##### ​J1.4.243 ClearPendingVirtualSError

##### J1.4.243 ClearPendingVirtualSError

<div>

    // ClearPendingVirtualSError()
    // ===========================
    // Clear a pending virtual SError exception.
    func ClearPendingVirtualSError()
    begin
        if ELUsingAArch32(EL2) then
            HCR().VA      = ‘0’;
        else
            HCR_EL2().VSE = ‘0’;
        end;
    end;

</div>
