from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from sklearn.metrics import mean_squared_error, r2_score


def gompertz(week, asymptote, growth_rate, inflection_week):
    return asymptote * np.exp(-np.exp(-growth_rate * (week - inflection_week)))


def fit_by_treatment(data: pd.DataFrame) -> pd.DataFrame:
    results = []
    for treatment, group in data.groupby('Treatment'):
        x = group['Week'].to_numpy(dtype=float)
        y = group['Weight'].to_numpy(dtype=float)
        initial_guess = [y.max(), 0.5, np.median(x)]
        params, _ = curve_fit(gompertz, x, y, p0=initial_guess, maxfev=10000)
        fitted = gompertz(x, *params)
        results.append({
            'Treatment': treatment,
            'A': params[0],
            'k': params[1],
            't_i': params[2],
            'R2': r2_score(y, fitted),
            'RMSE': np.sqrt(mean_squared_error(y, fitted)),
        })
    return pd.DataFrame(results).round(6)


def create_plot(data: pd.DataFrame, results: pd.DataFrame, output_path: Path) -> None:
    plt.figure(figsize=(9, 6))
    for treatment, group in data.groupby('Treatment'):
        x = group['Week'].to_numpy(dtype=float)
        y = group['Weight'].to_numpy(dtype=float)
        row = results.loc[results['Treatment'] == treatment].iloc[0]
        x_line = np.linspace(x.min(), x.max(), 100)
        y_line = gompertz(x_line, row['A'], row['k'], row['t_i'])
        plt.scatter(x, y, label=f'{treatment} observed')
        plt.plot(x_line, y_line, label=f'{treatment} fitted')
    plt.title('Gompertz growth fit by treatment')
    plt.xlabel('Week')
    plt.ylabel('Average weight')
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def main(project_root: str | Path = '.') -> None:
    project_root = Path(project_root)
    data_path = project_root / 'data' / 'raw' / 'abo_growth_data.csv'
    tables_dir = project_root / 'reports' / 'tables'
    figures_dir = project_root / 'reports' / 'figures'
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(data_path)
    results = fit_by_treatment(data)
    results.to_csv(tables_dir / 'gompertz_fit_results.csv', index=False)
    create_plot(data, results, figures_dir / 'gompertz_growth_fit_by_treatment.png')
    print(results)


if __name__ == '__main__':
    main(Path(__file__).resolve().parents[1])
