##### ​J1.2.77 SPEEncodeEVL

##### J1.2.77 SPEEncodeEVL

<div>

    // SPEEncodeEVL()
    // ==============
    // Encodes an integer vector length into the evl field for the SPE operation type packet.
    func SPEEncodeEVL(vl : integer) => bits(3)
    begin
        var evl : bits(3);
        if vl <= 32 then
            evl = ‘000’;
        elsif vl <= 64 then
            evl = ‘001’;
        elsif vl <= 128 then
            evl = ‘010’;
        elsif vl <= 256 then
            evl = ‘011’;
        elsif vl <= 512 then
            evl = ‘100’;
        elsif vl <= 1024 then
            evl = ‘101’;
        elsif vl <= 2048 then
            evl = ‘110’;
        else
            if IsFeatureImplemented(FEAT_SPE_SME) then
                evl = ‘111’;
            else
                unreachable;
            end;
        end;
        return evl;
    end;

</div>
