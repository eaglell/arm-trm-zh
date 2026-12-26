##### ​J1.4.208 VirtualCounterTimer

##### J1.4.208 VirtualCounterTimer

<div>

    // VirtualCounterTimer()
    // =====================
    // Returns the Counter-Timer Virtual Count value, the value is as read by CurrentEL to CNTVCT_EL0.
    func VirtualCounterTimer() => bits(64)
    begin
        var cntvct : bits(64);
        if PSTATE.EL != EL3 then
            if HaveEL(EL2) && !ELIsInHost(PSTATE.EL) then
                cntvct = PhysicalCountInt() - CNTVOFF_EL2();
            else
                cntvct = PhysicalCountInt();
            end;
        else
            if HaveEL(EL2) && !ELUsingAArch32(EL2) then
                cntvct = PhysicalCountInt() - CNTVOFF_EL2();
            elsif HaveEL(EL2) && ELUsingAArch32(EL2) then
                cntvct = PhysicalCountInt() - CNTVOFF();
            else
                cntvct = PhysicalCountInt();
            end;
        end;
        return cntvct;
    end;

</div>
