##### ​J1.2.466 PredCountTest

##### J1.2.466 PredCountTest

<div>

    // PredCountTest()
    // ===============
    func PredCountTest(elements : integer, count : integer, invert : boolean) => bits(4)
    begin
        var n, z, c, v : bit;
        z = (if count == 0 then ‘1’ else ‘0’);              // none active
        if !invert then
            n = (if count != 0 then ‘1’ else ‘0’);          // first active
            c = (if count == elements then ‘0’ else ‘1’);   // NOT last active
        else
            n = (if count == elements then ‘1’ else ‘0’);   // first active
            c = (if count != 0 then ‘0’ else ‘1’);          // NOT last active
        end;
        v = ‘0’;
        return n::z::c::v;
    end;

</div>
