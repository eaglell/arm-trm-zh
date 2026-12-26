##### ​J1.2.264 GetCurrentDomainPPIMask

##### J1.2.264 GetCurrentDomainPPIMask

<div>

    // GetCurrentDomainPPIMask()
    // =========================
    // Returns a mask of PPIs assigned to the current domain.
    func GetCurrentDomainPPIMask(n : integer) => bits(64)
    begin
        var mask : bits(64) = Zeros{64};
        for x = 0 to 63 do
            if IsPPIAssignedToCurrentDomain((n * 64) + x) then
                mask[x] = ‘1’;
            end;
        end;
        return mask;
    end;

</div>
