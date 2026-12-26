##### ​J1.2.95 SPEProfilingStopped

##### J1.2.95 SPEProfilingStopped

<div>

    // SPEProfilingStopped()
    // =====================
    readonly func SPEProfilingStopped() => boolean
    begin
        var stopped : boolean = (PMBSR_EL1().S == ‘1’);
        if IsFeatureImplemented(FEAT_SPE_EXC) then
            if HaveEL(EL3) && MDCR_EL3().PMSEE == ‘1x’ then
                stopped = stopped || (PMBSR_EL3().S == ‘1’);
            end;
            if EffectivePMSCR_EL2_EE() == ‘1x’ then
                stopped = stopped || (PMBSR_EL2().S == ‘1’);
            end;
        end;
        return stopped;
    end;

</div>
