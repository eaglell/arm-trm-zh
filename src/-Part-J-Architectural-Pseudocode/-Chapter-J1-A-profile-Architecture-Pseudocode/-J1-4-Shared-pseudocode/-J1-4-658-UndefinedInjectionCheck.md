##### ​J1.4.658 UndefinedInjectionCheck

##### J1.4.658 UndefinedInjectionCheck

<div>

    // UndefinedInjectionCheck()
    // =========================
    // Check PSTATE.UINJ to determine if execution of the current
    // instruction should cause an Undefined exception.
    func UndefinedInjectionCheck()
    begin
        if IsFeatureImplemented(FEAT_UINJ) && PSTATE.UINJ == ‘1’ then
            Undefined();
        end;
    end;

</div>
