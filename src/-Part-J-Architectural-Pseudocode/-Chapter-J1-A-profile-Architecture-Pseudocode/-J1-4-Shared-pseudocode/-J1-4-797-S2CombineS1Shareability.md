##### ​J1.4.797 S2CombineS1Shareability

##### J1.4.797 S2CombineS1Shareability

<div>

    // S2CombineS1Shareability()
    // =========================
    // Combine stage 2 shareability with stage 1
    func S2CombineS1Shareability(s1_shareability : Shareability,
                                 s2_shareability : Shareability) => Shareability
    begin
        if (s1_shareability == Shareability_OSH ||
                s2_shareability == Shareability_OSH) then
            return Shareability_OSH;
        elsif (s1_shareability == Shareability_ISH ||
                s2_shareability == Shareability_ISH) then
            return Shareability_ISH;
        else
            return Shareability_NSH;
        end;
    end;

</div>
