##### ​J1.4.6 OSLockStatus

##### J1.4.6 OSLockStatus

<div>

    // OSLockStatus()
    // ==============
    // Returns the state of the OS Lock.
    readonly func OSLockStatus() => boolean
    begin
        return (if ELUsingAArch32(EL1) then DBGOSLSR().OSLK else OSLSR_EL1().OSLK) == ‘1’;
    end;

</div>
