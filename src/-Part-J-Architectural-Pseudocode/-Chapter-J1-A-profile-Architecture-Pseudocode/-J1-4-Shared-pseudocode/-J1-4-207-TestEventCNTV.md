##### ​J1.4.207 TestEventCNTV

##### J1.4.207 TestEventCNTV

<div>

    // TestEventCNTV()
    // ===============
    // Generate Event stream from the virtual counter
    func TestEventCNTV(prev_physical_count : bits(64), current_physical_count : bits(64))
    begin
        var offset : bits(64);
        var samplebit, previousbit : bit;
        var n : integer;
        if (EffectiveHCR_EL2_E2H()::EffectiveTGE() != ‘11’ &&
              CNTKCTL_EL1().EVNTEN == ‘1’) then
            n = UInt(CNTKCTL_EL1().EVNTI);
            if IsFeatureImplemented(FEAT_ECV) && CNTKCTL_EL1().EVNTIS == ‘1’ then
                n = n + 8;
            end;
            offset      = if HaveEL(EL2) then CNTVOFF_EL2() else Zeros{64};
            samplebit   = (current_physical_count - offset)[n];
            previousbit = (prev_physical_count - offset)[n];
            if CNTKCTL_EL1().EVNTDIR == ‘0’ then
                if previousbit == ‘0’ && samplebit == ‘1’ then SetEventRegister(); end;
            else
                if previousbit == ‘1’ && samplebit == ‘0’ then SetEventRegister(); end;
            end;
        end;
        return;
    end;

</div>
