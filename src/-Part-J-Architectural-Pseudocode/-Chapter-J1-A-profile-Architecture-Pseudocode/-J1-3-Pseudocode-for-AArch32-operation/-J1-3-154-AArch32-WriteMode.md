##### ​J1.3.154 AArch32_WriteMode

##### J1.3.154 AArch32_WriteMode

<div>

    // AArch32_WriteMode()
    // ===================
    // Function for dealing with writes to PSTATE.M from AArch32 state only.
    // This ensures that PSTATE.EL and PSTATE.SP are always valid.
    func AArch32_WriteMode(mode : bits(5))
    begin
        let (valid, el) : (boolean, bits(2)) = ELFromM32(mode);
        assert valid;
        PSTATE.M   = mode;
        PSTATE.EL  = el;
        PSTATE.nRW = ‘1’;
        PSTATE.SP  = (if mode IN {M32_User, M32_System} then ‘0’ else ‘1’);
        return;
    end;

</div>
