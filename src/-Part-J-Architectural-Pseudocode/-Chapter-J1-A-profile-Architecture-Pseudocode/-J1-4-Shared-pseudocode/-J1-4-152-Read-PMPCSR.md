##### ​J1.4.152 Read_PMPCSR

##### J1.4.152 Read_PMPCSR

<div>

    // Read_PMPCSR()
    // =============
    func Read_PMPCSR(memory_mapped : boolean) => bits(64)
    begin
        // The Software lock is OPTIONAL.
        var update : boolean = !memory_mapped || PMLSR().SLK == ‘0’; // Software locked: no side-effects
        if IsFeatureImplemented(FEAT_PCSRv8p9) && update then
            if IsFeatureImplemented(FEAT_PMUv3_SS) && PMPCSCTL().SS == ‘1’ then
                update = FALSE;
            elsif PMPCSCTL().[IMP, EN] == ‘10’ || (PMPCSCTL().IMP == ‘0’ && PCSRSuspended()) then
                pc_sample.valid = FALSE;
                SetPCSRActive();
            end;
        end;
        if pc_sample.valid then
            if update then SetPCSample(); end;
            return PMPCSR();
        else
            if update then SetPCSRUnknown(); end;
            return (ARBITRARY : bits(32) :: Ones{32});
        end;
    end;

</div>
