# 데이터

이 폴더의 데이터 파일은 저장소에 올리지 않습니다.

1. [PHME 2021 Data Challenge 공식 저장소](https://github.com/PHME-Datachallenge/Data-Challenge-2021)에서 `Data/` 폴더의 zip 4개를 받습니다.
   - `model_traning_tuning_p1.zip`, `model_traning_tuning_p2.zip`, `model_testing.zip`, `model_refinement.zip`
2. 이 폴더 안에 `raw/` 폴더를 만들고 zip 4개를 각각 풀어 넣습니다. (`__MACOSX` 폴더는 지워도 됩니다)
3. `python src/build_windows.py data/raw data/processed` 를 실행하면 실험 x 10초 구간 표가 만들어집니다.

라이선스: CC BY-NC-SA 4.0. 출처: Biggio et al. (2021), "PHME Data Challenge", European Conference of the PHM Society.
