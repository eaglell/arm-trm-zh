##### ​J1.4.617 EffectivelyAtEL0NotInHost

##### J1.4.617 EffectivelyAtEL0NotInHost

<div>

    // EffectivelyAtEL0NotInHost()
    // ===========================
    // Accesses from EL0 when the Effective value of HCR_EL2().[E2H, TGE] != ‘11’ will be
    // trapped or Undefined.
    func EffectivelyAtEL0NotInHost() => boolean
    begin
        return (PSTATE.EL == EL0 && !ELIsInHost(EL0));
    end;

</div>
