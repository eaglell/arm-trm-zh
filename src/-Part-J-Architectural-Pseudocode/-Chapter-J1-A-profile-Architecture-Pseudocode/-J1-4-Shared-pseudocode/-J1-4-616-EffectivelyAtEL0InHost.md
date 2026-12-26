##### ​J1.4.616 EffectivelyAtEL0InHost

##### J1.4.616 EffectivelyAtEL0InHost

<div>

    // EffectivelyAtEL0InHost()
    // ========================
    // Accesses from EL0 when the Effective value of HCR_EL2().[E2H, TGE] == ‘11’ will be trapped
    // or Undefined.
    func EffectivelyAtEL0InHost() => boolean
    begin
        return (PSTATE.EL == EL0 && ELIsInHost(EL0));
    end;

</div>
