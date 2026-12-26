##### ​J1.4.204 IsTimerConditionMet

##### J1.4.204 IsTimerConditionMet

<div>

    // IsTimerConditionMet()
    // =====================
    func IsTimerConditionMet(offset : bits(64), compare_value : bits(64),
                             enable : bits(1), imask : bits(1), intid : InterruptID) => boolean
    begin
        var condition_met : boolean;
        var level : Signal;
        condition_met = (UInt(PhysicalCountInt() - offset) - UInt(compare_value)) >= 0;
        level = if condition_met && imask == ‘0’ && enable == ‘1’ then HIGH else LOW;
        SetInterruptRequestLevel(intid, level);
        return condition_met;
    end;

</div>
