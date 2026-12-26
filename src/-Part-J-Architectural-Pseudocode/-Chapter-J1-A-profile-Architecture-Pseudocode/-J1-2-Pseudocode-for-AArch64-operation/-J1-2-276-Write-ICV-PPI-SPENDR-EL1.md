##### ​J1.2.276 Write_ICV_PPI_SPENDR_EL1

##### J1.2.276 Write_ICV_PPI_SPENDR_EL1

<div>

    // Write_ICV_PPI_SPENDR_EL1()
    // ==========================
    // System register write to ICV_PPI_SPENDR_EL1(n).
    func Write_ICV_PPI_SPENDR_EL1(n : integer, value_in : bits(64))
    begin
        ICH_PPI_PENDR_EL2(n) = ICH_PPI_PENDR_EL2(n) OR (value_in AND GetICVPendingWritablePPIMask(n));
    end;

</div>
