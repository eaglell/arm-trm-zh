##### ​J1.2.266 GetICCWritablePPIMask

##### J1.2.266 GetICCWritablePPIMask

<div>

    // GetICCWritablePPIMask()
    // =======================
    // Returns the mask of PPIs writable through ICC_PPI_*_EL1(n).
    func GetICCWritablePPIMask(n : integer) => bits(64)
    begin
        var mask : bits(64) = GetImplementedPPIMask(n);
        if PSTATE.EL IN {EL2, EL1} then
            mask = mask AND GetCurrentDomainPPIMask(n);
        end;
        return mask;
    end;

</div>
