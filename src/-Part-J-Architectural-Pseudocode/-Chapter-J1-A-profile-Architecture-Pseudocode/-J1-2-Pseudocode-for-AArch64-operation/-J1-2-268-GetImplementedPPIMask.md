##### ​J1.2.268 GetImplementedPPIMask

##### J1.2.268 GetImplementedPPIMask

<div>

    // GetImplementedPPIMask()
    // =======================
    // Returns a mask of implemented PPIs for ICC_PPI_*_EL1(n) and ICV_PPI_*_EL1(n).
    func GetImplementedPPIMask(n : integer) => bits(64)
    begin
        var mask : bits(64) = Zeros{64};
        for x = 0 to 63 do
            if IsPPIImplemented((n * 64) + x) then
                mask[x] = ‘1’;
            end;
        end;
        return mask;
    end;

</div>
