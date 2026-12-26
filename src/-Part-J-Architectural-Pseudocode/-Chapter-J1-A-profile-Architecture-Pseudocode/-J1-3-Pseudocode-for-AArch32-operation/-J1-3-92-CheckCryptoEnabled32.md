##### ​J1.3.92 CheckCryptoEnabled32

##### J1.3.92 CheckCryptoEnabled32

<div>

    // CheckCryptoEnabled32()
    // ======================
    func CheckCryptoEnabled32()
    begin
        CheckAdvSIMDEnabled();
        // Return from CheckAdvSIMDEnabled() occurs only if access is permitted
        return;
    end;

</div>
