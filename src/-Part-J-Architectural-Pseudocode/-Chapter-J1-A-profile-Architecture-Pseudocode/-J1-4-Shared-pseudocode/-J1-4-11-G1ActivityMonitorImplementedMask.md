##### ​J1.4.11
G1ActivityMonitorImplementedMask

##### J1.4.11 G1ActivityMonitorImplementedMask

<div>

    // G1ActivityMonitorImplementedMask()
    // ==================================
    // Return the implementation-defined G1 activity monitor mask.
    func G1ActivityMonitorImplementedMask() => bits(16)
    begin
        assert NUM_AMU_CG1_MONITORS <= 16;
        var mask : bits(16) = Zeros{16};
        for i = 0 to (NUM_AMU_CG1_MONITORS-1) do
            mask[i] = if IsG1ActivityMonitorImplemented(i) then ‘1’ else ‘0’;
        end;
        return mask;
    end;

</div>
