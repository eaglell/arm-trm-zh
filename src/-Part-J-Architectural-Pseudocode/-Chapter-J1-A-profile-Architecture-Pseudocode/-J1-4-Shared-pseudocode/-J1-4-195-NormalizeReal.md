##### ​J1.4.195 NormalizeReal

##### J1.4.195 NormalizeReal

<div>

    // NormalizeReal
    // =============
    // Normalizes x to the form 1.xxx... x 2^y and returns (mantissa, exponent)
    pure func NormalizeReal(x : real) => (real, integer)
    begin
        let exponent : integer = ILog2(x);
        let mantissa : real = x / (2.0 ^ exponent);
        return (mantissa, exponent);
    end;

</div>
