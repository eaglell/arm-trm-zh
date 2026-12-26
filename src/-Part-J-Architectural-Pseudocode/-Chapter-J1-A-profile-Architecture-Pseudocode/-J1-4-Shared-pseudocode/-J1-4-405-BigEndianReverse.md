##### ​J1.4.405 BigEndianReverse

##### J1.4.405 BigEndianReverse

<div>

    // BigEndianReverse()
    // ==================
    pure func BigEndianReverse{width}(value : bits(width)) => bits(width)
    begin
        assert width IN {8, 16, 32, 64, 128, 256};
        if width == 8 then return value; end;
        return Reverse{width}(value, 8);
    end;

</div>
