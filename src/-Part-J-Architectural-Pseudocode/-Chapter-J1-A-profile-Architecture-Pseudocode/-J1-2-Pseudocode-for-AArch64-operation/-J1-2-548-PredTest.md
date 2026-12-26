##### ​J1.2.548 PredTest

##### J1.2.548 PredTest

<div>

    // PredTest()
    // ==========
    func PredTest{N}(mask : bits(N), result : bits(N), esize : integer) => bits(4)
    begin
        let n : bit = FirstActive{N}(mask, result, esize);
        let z : bit = NoneActive{N}(mask, result, esize);
        let c : bit = NOT LastActive{N}(mask, result, esize);
        let v : bit = ‘0’;
        return n::z::c::v;
    end;

</div>
