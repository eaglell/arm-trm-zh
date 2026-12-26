##### ​J1.2.269
Write_ICC_PPI_CACTIVER_EL1

##### J1.2.269 Write_ICC_PPI_CACTIVER_EL1

<div>

    // Write_ICC_PPI_CACTIVER_EL1()
    // ============================
    // System register write to ICC_PPI_CACTIVER_EL1(n).
    func Write_ICC_PPI_CACTIVER_EL1(n : integer, value_in : bits(64))
    begin
        ICC_PPI_SACTIVER_EL1(n) = (ICC_PPI_SACTIVER_EL1(n)
                                   AND NOT (value_in AND GetICCWritablePPIMask(n)));
    end;

</div>
