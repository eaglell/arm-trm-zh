##### ​J1.3.244 AArch32_S2StartLevel

##### J1.3.244 AArch32_S2StartLevel

<div>

    // AArch32_S2StartLevel()
    // ======================
    // Determine the initial lookup level when performing a stage 2 translation
    // table walk
    func AArch32_S2StartLevel(sl0 : bits(2)) => integer
    begin
        return 2 - UInt(sl0);
    end;

</div>
