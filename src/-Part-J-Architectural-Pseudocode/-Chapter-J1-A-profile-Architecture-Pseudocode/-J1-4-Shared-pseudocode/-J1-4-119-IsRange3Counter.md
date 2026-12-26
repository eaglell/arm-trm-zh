##### ​J1.4.119 IsRange3Counter

##### J1.4.119 IsRange3Counter

<div>

    // IsRange3Counter()
    // =================
    // Returns TRUE if the counter is in the third range.
    func IsRange3Counter(n : integer) => boolean
    begin
        return PMUCounterRange_R3 == GetPMUCounterRange(n);
    end;

</div>
