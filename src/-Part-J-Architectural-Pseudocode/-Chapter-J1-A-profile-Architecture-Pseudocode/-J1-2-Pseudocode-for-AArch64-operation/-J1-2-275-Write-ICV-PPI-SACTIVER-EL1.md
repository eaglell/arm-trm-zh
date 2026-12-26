##### ​J1.2.275
Write_ICV_PPI_SACTIVER_EL1

##### J1.2.275 Write_ICV_PPI_SACTIVER_EL1

<div>

    // Write_ICV_PPI_SACTIVER_EL1()
    // ============================
    // System register write to ICV_PPI_SACTIVER_EL1(n).
    func Write_ICV_PPI_SACTIVER_EL1(n : integer, value_in : bits(64))
    begin
        ICH_PPI_ACTIVER_EL2(n) = ICH_PPI_ACTIVER_EL2(n) OR (value_in AND GetImplementedPPIMask(n));
    end;

</div>
