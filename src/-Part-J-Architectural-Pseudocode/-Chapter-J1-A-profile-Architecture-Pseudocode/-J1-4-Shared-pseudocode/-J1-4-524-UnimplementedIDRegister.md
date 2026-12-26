##### ​J1.4.524 UnimplementedIDRegister

##### J1.4.524 UnimplementedIDRegister

<div>

    // UnimplementedIDRegister()
    // =========================
    // Trap access to unimplemented encodings in the feature ID register space.
    func UnimplementedIDRegister()
    begin
        if IsFeatureImplemented(FEAT_IDST) then
            if EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() then
                AArch64_SystemAccessTraptoEL1orEL2(0x18);
            else
                AArch64_SystemAccessTrap(PSTATE.EL, 0x18);
            end;
        end;
        Undefined();
    end;

</div>
