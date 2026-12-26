##### ​J1.4.203 GenericCounterTick

##### J1.4.203 GenericCounterTick

<div>

    // GenericCounterTick()
    // ====================
    // Increments PhysicalCount value for every clock tick.
    func GenericCounterTick()
    begin
        var prev_physical_count : bits(64);
        if CNTCR().EN == ‘0’ then
            if !HaveAArch64() then
                AArch32_CheckTimerConditions();
            else
                AArch64_CheckTimerConditions();
            end;
            return;
        end;
        prev_physical_count = PhysicalCountInt();
        if IsFeatureImplemented(FEAT_CNTSC) && CNTCR().SCEN == ‘1’ then
            PhysicalCount = PhysicalCount + ZeroExtend{88}(CNTSCR());
        else
            PhysicalCount[87:24] = PhysicalCount[87:24] + 1;
        end;
        if !HaveAArch64() then
            AArch32_CheckTimerConditions();
        else
            AArch64_CheckTimerConditions();
        end;
        TestEventCNTP(prev_physical_count, PhysicalCountInt());
        TestEventCNTV(prev_physical_count, PhysicalCountInt());
        return;
    end;

</div>
