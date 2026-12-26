##### ​J1.2.265
GetICCPendingWritablePPIMask

##### J1.2.265 GetICCPendingWritablePPIMask

<div>

    // GetICCPendingWritablePPIMask()
    // ==============================
    // Returns the mask of PPIs writable through ICC_PPI_*PENDR_EL1(n).
    func GetICCPendingWritablePPIMask(n : integer) => bits(64)
    begin
        return GetICCWritablePPIMask(n) AND NOT ICC_PPI_HMR_EL1(n);
    end;

</div>
