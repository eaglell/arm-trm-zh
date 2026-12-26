##### ​J1.2.471 ZAvector

##### J1.2.471 ZAvector

<div>

    // ZAvector - accessor
    // ===================
    accessor ZAvector{width}(index : integer) <=> value : bits(width)
    begin
        getter
            assert width == CurrentSVL();
            assert index >= 0 && index < (width DIV 8);
            return _ZA[[index]][width-1:0];
        end;
        setter
            assert width == CurrentSVL();
            assert index >= 0 && index < (width DIV 8);
            if ConstrainUnpredictableBool(Unpredictable_SMEZEROUPPER) then
                _ZA[[index]] = ZeroExtend{MAX_VL}(value);
            else
                _ZA[[index]][width-1:0] = value;
            end;
        end;
    end;

</div>
