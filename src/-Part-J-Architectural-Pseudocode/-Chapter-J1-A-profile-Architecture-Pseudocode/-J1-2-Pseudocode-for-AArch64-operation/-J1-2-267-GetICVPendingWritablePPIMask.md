##### ​J1.2.267
GetICVPendingWritablePPIMask

##### J1.2.267 GetICVPendingWritablePPIMask

<div>

    // GetICVPendingWritablePPIMask()
    // ==============================
    // Returns the mask of PPIs writable through ICV_PPI_*PENDR_EL1(n).
    func GetICVPendingWritablePPIMask(n : integer) => bits(64)
    begin
        return GetImplementedPPIMask(n) AND NOT ICV_PPI_HMR_EL1(n);
    end;

</div>
