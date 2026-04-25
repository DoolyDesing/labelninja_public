import styles from './Preview.module.scss'

import { labelDataContext } from '@Editor/Editor.jsx'
import { useContext } from 'react'

export default function Preview() {
	const labelData = useContext(labelDataContext).labelData

	return (
		<>
			<div className={styles.previewContainer}>
				<div className={styles.teethTop}></div>
				<div className={styles.preview}>
					<header>
						<h2 style={{ fontWeight: labelData.styles.bold ? 'bold' : null }}>
							{labelData.topic}
						</h2>
					</header>
					<main>
						<ul
							style={{
								textAlign: labelData.styles.align,
								textTransform: labelData.styles.uppercase
									? 'uppercase'
									: 'none',
							}}
						>
							{labelData.extra_info.map(info => {
								return (
									<li
										key={info.id}
										style={{ fontSize: labelData.styles.fontSize }}
									>
										{info.value}
									</li>
								)
							})}
						</ul>
					</main>
					<footer>
						<div className={styles.barcodeImg}></div>
						<h2 className={styles.barcodeNum}>{labelData.barcode}</h2>
					</footer>
				</div>
				<div className={styles.teethBottom}></div>
			</div>
		</>
	)
}
