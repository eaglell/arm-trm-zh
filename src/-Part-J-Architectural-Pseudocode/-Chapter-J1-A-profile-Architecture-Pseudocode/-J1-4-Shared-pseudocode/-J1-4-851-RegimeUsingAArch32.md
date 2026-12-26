##### ​J1.4.851 RegimeUsingAArch32

##### J1.4.851 RegimeUsingAArch32

<div>

    // RegimeUsingAArch32()
    // ====================
    // Determine if the EL controlling the regime executes in AArch32 state
    func RegimeUsingAArch32(regime : Regime) => boolean
    begin
        case regime of
            when Regime_EL10 => return ELUsingAArch32(EL1);
            when Regime_EL30 => return TRUE;
            when Regime_EL20 => return FALSE;
            when Regime_EL2  => return ELUsingAArch32(EL2);
            when Regime_EL3  => return FALSE;
        end;
    end;

</div>
