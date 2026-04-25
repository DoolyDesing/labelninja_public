// Стили
import styles from './Main.module.scss'

// Компоненты
import InfoEditorContainer from './components/InfoEditorContainer/InfoEditorContainer.jsx'
import Preview from './components/Preview/Preview'
import StyleEditorContainer from './components/StyleEditorContainer/StyleEditorContainer.jsx'

export default function Main() {
	return (
		<>
			<main className={styles.Main}>
				<Preview />
				<InfoEditorContainer />
				<StyleEditorContainer />
			</main>
		</>
	)
}
